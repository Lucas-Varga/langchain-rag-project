from pathlib import Path
from langchain_unstructured import UnstructuredLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def criardb():
    documentos = carregar_documentos("base")
    return print(documentos)


def carregar_documentos(caminho_pasta: str = "base") -> list:

    pasta = Path(r"/Users/vargalb/Documents/Automações/AgentRag/base")
    if not pasta.exists():
        raise FileNotFoundError(f"A pasta '{caminho_pasta}' não foi encontrada.")
    if not pasta.is_dir():
        raise NotADirectoryError(f"O caminho '{caminho_pasta}' não é uma pasta.")

    arquivos = [
        str(caminho)
        for caminho in pasta.rglob("*")
        if caminho.is_file() and not caminho.name.startswith(".")
    ]

    if not arquivos:
        print("Nenhum arquivo válido encontrado na pasta.")
        return []

    loader = UnstructuredLoader(file_path=arquivos, languages=["por"])
    return loader.load()


def dividir_chunks(documentos):
    separador_documentos = RecursiveCharacterTextSplitter(
         chunk_size=2000,
         chunk_overlap=500,
         lenth_function=len,
         add_start_index=True
    )
    chunks = separador_documentos.split_documents(documentos)
    return chunks


def vetorizar_chunks(cunks):
    pass

criardb()