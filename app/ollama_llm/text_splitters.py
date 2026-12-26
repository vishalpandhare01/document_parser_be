from langchain_text_splitters import RecursiveCharacterTextSplitter
from config.logging_config import logger

def chunks_document(file_data):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=50
    )

    section_size = 10000
    buffer = ""

    for data in file_data:

        buffer += data

        while len(buffer) >= section_size:

            section = buffer[:section_size]
            buffer = buffer[section_size:]

            for chunk in splitter.split_text(section):
                yield chunk

    # Process remaining text
    if buffer:
        for chunk in splitter.split_text(buffer):
            yield chunk