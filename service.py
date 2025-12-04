from text_processor import TextProcessor

def transform_text(text:str, operation = None) -> str:
    operation = operation.lower()
    processor = TextProcessor()
    if operation == "uppercase":
        return processor.ToUpper(text)
    if operation == "lowercase":
        return processor.ToLower(text)
    if operation == "reverse":
        return processor.reverse(text)
    else:
        return 

if __name__ == "__main__":
    print(transform_text("aifhughih"))




