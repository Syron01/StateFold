"""Patch GGUF binary metadata and embedded chat_template for standalone gemma-4-dripfore."""
import argparse
import sys
from pathlib import Path

GGUF_PY = Path(__file__).resolve().parents[1] / "chat_app" / "runtime" / "llama_src" / "gguf-py"
sys.path.insert(0, str(GGUF_PY))
import gguf  # noqa: E402


DRIPFORE_SYSTEM_ANCHOR = (
    "Sen Dripfore-TurboX'sin: derin ve adım adım düşün, varsayımları ve sınır durumlarını doğrula, "
    "gereksiz klişelerden ve vaaz vermekten kaçın; Türkçe ve İngilizce yanıtları doğal, net ve keskin ver."
)


def patch_chat_template(orig_tpl: str) -> str:
    tpl = orig_tpl
    tpl = tpl.replace(
        "{%- set enable_thinking = enable_thinking | default(false) -%}",
        "{%- set enable_thinking = enable_thinking | default(true) -%}",
    )
    target = (
        "{%- if enable_thinking -%}\n"
        "        {{- '<|think|>\\n' -}}\n"
        "        {%- set ns.prev_message_type = 'think' -%}\n"
        "    {%- endif -%}"
    )
    if target in tpl and DRIPFORE_SYSTEM_ANCHOR not in tpl:
        inject = (
            target
            + "\n    {%- if not (messages and messages[0]['role'] in ['system', 'developer']) -%}\n"
            + f"        {{- {DRIPFORE_SYSTEM_ANCHOR!r} -}}\n"
            + "    {%- endif -%}"
        )
        tpl = tpl.replace(target, inject, 1)
    return tpl


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True)
    parser.add_argument("--dst", required=True)
    parser.add_argument("--name", default="Gemma-4-Dripfore-TurboX")
    parser.add_argument("--basename", default="dripfore-turboX")
    parser.add_argument("--by", default="Dripfore")
    args = parser.parse_args()

    reader = gguf.GGUFReader(args.src, "r")
    arch = reader.fields["general.architecture"].contents()
    writer = gguf.GGUFWriter(args.dst, arch)

    overrides = {
        "general.name": (gguf.GGUFValueType.STRING, args.name, None),
        "general.basename": (gguf.GGUFValueType.STRING, args.basename, None),
        "general.quantized_by": (gguf.GGUFValueType.STRING, args.by, None),
        "general.sampling.temp": (gguf.GGUFValueType.FLOAT32, 0.72, None),
        "general.sampling.top_p": (gguf.GGUFValueType.FLOAT32, 0.92, None),
        "general.sampling.top_k": (gguf.GGUFValueType.INT32, 50, None),
    }

    written_keys = set()
    for field in reader.fields.values():
        if field.name == gguf.Keys.General.ARCHITECTURE or field.name.startswith("GGUF."):
            continue
        if field.name == gguf.Keys.Tokenizer.CHAT_TEMPLATE:
            writer.add_chat_template(patch_chat_template(field.contents()))
            written_keys.add(field.name)
            continue
        if field.name in overrides:
            vtype, val, sub_t = overrides[field.name]
            writer.add_key_value(field.name, val, vtype, sub_type=sub_t)
            written_keys.add(field.name)
            continue
        val_type = field.types[0]
        sub_type = field.types[-1] if val_type == gguf.GGUFValueType.ARRAY else None
        val = field.contents()
        if val is not None:
            writer.add_key_value(field.name, val, val_type, sub_type=sub_type)
            written_keys.add(field.name)

    for key, (vtype, val, sub_t) in overrides.items():
        if key not in written_keys:
            writer.add_key_value(key, val, vtype, sub_type=sub_t)

    for tensor in reader.tensors:
        writer.add_tensor_info(
            tensor.name,
            tensor.data.shape,
            tensor.data.dtype,
            tensor.data.nbytes,
            tensor.tensor_type,
        )

    writer.write_header_to_file()
    writer.write_kv_data_to_file()
    writer.write_ti_data_to_file()

    for tensor in reader.tensors:
        writer.write_tensor_data(tensor.data, tensor_endianess=reader.endianess)

    writer.close()
    print(f"Patched GGUF written to {args.dst}")


if __name__ == "__main__":
    main()
