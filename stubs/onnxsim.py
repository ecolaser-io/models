def simplify(model, *args, **kwargs):
    if isinstance(model, str):
        import onnx

        model = onnx.load(model)
    return model, True
