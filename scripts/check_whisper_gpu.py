




"""Probe Faster Whisper's GPU runtime without loading any weights."""
from ctypes import CDLL, byref, c_int, c_void_p

import ctranslate2
import faster_whisper


def check(status, operation):
    if status:
        raise RuntimeError(f"{operation} failed with status {status}")


def main():
    print("Faster Whisper", faster_whisper.__version__)
    print("CTranslate2", ctranslate2.__version__)
    supported = ctranslate2.get_supported_compute_types("cuda")
    print("CUDA compute types", sorted(supported))
    if "int8_float16" not in supported:
        raise RuntimeError("GPU does not support int8_float16")
    runtime = CDLL("libcudart.so.12")
    version = c_int()
    check(runtime.cudaRuntimeGetVersion(byref(version)), "CUDA runtime")
    print("CUDA runtime", version.value)
    for name, library, create, destroy in [
        ("cuBLAS", "libcublas.so.12", "cublasCreate_v2", "cublasDestroy_v2"),
        ("cuDNN", "libcudnn.so.9", "cudnnCreate", "cudnnDestroy"),
    ]:
        lib = CDLL(library)
        handle = c_void_p()
        check(getattr(lib, create)(byref(handle)), create)
        check(getattr(lib, destroy)(handle), destroy)
        print(name, "OK")


if __name__ == "__main__":
    main()
