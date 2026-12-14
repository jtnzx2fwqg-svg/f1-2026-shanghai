#!/usr/bin/env python3
"""
將 97.4 MB 的 shanghai_international_circuit_2018_layout.glb 貼圖最佳化，
縮小體積與 iPhone 15 Pro Safari 的 GPU 記憶體佔用，並直接存進 assets/track/。

用法：
  pip install pillow
  python3 optimize_track.py /路徑/shanghai_international_circuit_2018_layout.glb
"""
import os
import io
import sys
import json
import struct
from PIL import Image


def pad4(data: bytes, pad_byte: bytes = b"\x00") -> bytes:
    rem = len(data) % 4
    return data if rem == 0 else data + pad_byte * (4 - rem)


def optimize_glb(src_path: str, dst_path: str, max_dim: int = 1024, jpeg_quality: int = 84):
    with open(src_path, "rb") as f:
        magic, version, total_len = struct.unpack("<4sII", f.read(12))
        if magic != b"glTF":
            raise ValueError("不是有效的 GLB 檔案")
        jlen, _ = struct.unpack("<I4s", f.read(8))
        gltf = json.loads(f.read(jlen).decode("utf-8"))
        blen, _ = struct.unpack("<I4s", f.read(8))
        bin_data = f.read(blen)

    bvs = gltf.get("bufferViews", [])
    imgs = gltf.get("images", [])
    img_bv_map = {img["bufferView"]: idx for idx, img in enumerate(imgs) if "bufferView" in img}

    new_chunks = []
    offset = 0
    for bv_idx, bv in enumerate(bvs):
        orig_off = bv.get("byteOffset", 0)
        orig_len = bv["byteLength"]
        raw = bin_data[orig_off : orig_off + orig_len]

        if bv_idx in img_bv_map:
            img_idx = img_bv_map[bv_idx]
            try:
                im = Image.open(io.BytesIO(raw))
                has_alpha = im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info)
                w, h = im.size
                if max(w, h) > max_dim:
                    scale = max_dim / float(max(w, h))
                    im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.Resampling.LANCZOS)
                out_buf = io.BytesIO()
                if has_alpha:
                    if im.mode != "RGBA":
                        im = im.convert("RGBA")
                    im.save(out_buf, format="PNG", optimize=True)
                    mime = "image/png"
                else:
                    if im.mode != "RGB":
                        im = im.convert("RGB")
                    im.save(out_buf, format="JPEG", quality=jpeg_quality, optimize=True)
                    mime = "image/jpeg"
                opt = out_buf.getvalue()
                if len(opt) < len(raw):
                    raw = opt
                    imgs[img_idx]["mimeType"] = mime
            except Exception as e:
                print(f"[略過貼圖 {img_idx}] {e}")

        padded = pad4(raw, b"\x00")
        bv["byteOffset"] = offset
        bv["byteLength"] = len(raw)
        new_chunks.append(padded)
        offset += len(padded)

    new_bin = b"".join(new_chunks)
    if gltf.get("buffers"):
        gltf["buffers"][0]["byteLength"] = len(new_bin)

    json_bytes = pad4(json.dumps(gltf, separators=(",", ":")).encode("utf-8"), b" ")
    bin_bytes = pad4(new_bin, b"\x00")
    total_out = 12 + 8 + len(json_bytes) + 8 + len(bin_bytes)

    os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    with open(dst_path, "wb") as out:
        out.write(struct.pack("<4sII", b"glTF", 2, total_out))
        out.write(struct.pack("<I4s", len(json_bytes), b"JSON"))
        out.write(json_bytes)
        out.write(struct.pack("<I4s", len(bin_bytes), b"BIN\x00"))
        out.write(bin_bytes)

    orig_mb = os.path.getsize(src_path) / (1024 * 1024)
    new_mb = os.path.getsize(dst_path) / (1024 * 1024)
    print(f"完成！{orig_mb:.2f} MB -> {new_mb:.2f} MB (輸出至 {dst_path})")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法：python3 optimize_track.py <你的上海賽道.glb路徑>")
        sys.exit(1)
    src = sys.argv[1]
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "track", "shanghai_international_circuit_2018_layout.glb")
    optimize_glb(src, dst)
