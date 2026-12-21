def main() -> None:
    try:
        import torch
    except (ImportError, OSError):
        print("PyTorch unavailable")
        print("CUDA available to PyTorch: NO")
        print("CUDA version: unknown")
        return

    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA version: {torch.version.cuda or 'unavailable'}")
    try:
        available = torch.cuda.is_available()
        print(f"CUDA available to PyTorch: {'YES' if available else 'NO'}")
        if available:
            gpu = torch.cuda.get_device_properties(0)
            print(f"GPU: {gpu.name}")
            print(f"Memory: {gpu.total_memory / 2**30:.2f} GiB")
    except (RuntimeError, OSError, AssertionError):
        print("CUDA device information unavailable")


if __name__ == "__main__":
    main()
