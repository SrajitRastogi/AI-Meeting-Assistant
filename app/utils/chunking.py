from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=150,
        chunk_overlap=20,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )

    split_texts = splitter.split_text(text)
    print(f"Split {len(text)} documents into {len(split_texts)} chunks")

    # if split_texts:
    #     print(f"\nExample chunk:")
    #     print(f"Content: {split_texts[0].page_content[:200]}...")
    #     print(f"Metadata: {split_texts[0].metadata}")


    return split_texts