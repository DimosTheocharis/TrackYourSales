from llama_index.core import VectorStoreIndex
import os

class FolderVectorStoreIndex(object):
    '''
        A wrapper around LlamaIndex's VectorStoreIndex that manages document indexing
        using files stored inside a local folder.
    '''
    def __init__(self, folderPath: str):
        self.index = VectorStoreIndex.from_documents([])
        self.queryEngine = self.index.as_query_engine(similarity_top_k=4)
        self.folderPath = folderPath

        if (not os.path.isdir(folderPath)):
            print(f"Creating directory '{self.folderPath}' because it does not exist...")
            os.mkdir(self.folderPath)