from llama_index.core import VectorStoreIndex
from salesSchema import SalesSchema
import os, json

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


    
        if (not os.path.isdir(folderPath)):
            print(f"Creating directory '{self.folderPath}' because it does not exist...")
            os.mkdir(self.folderPath)


    def indexFile(self, fileName: str, data: any):
        SalesSchema.validate(data)

        # check if file already exists
        if (os.path.join(self.folderPath, fileName)):
            # TODO: Tell user file already exists, if he wants to override the contents of the file.
            pass

        documents = SalesSchema.convertDataToDocuments(data)

        for document in documents:
            if (document.doc_id in self.index.ref_doc_info):
                print(f'❌ Document {document.doc_id} is already indexed')
                print(document)
            else:
                self.index.insert(document)
                print(f'✅ Added document {document.doc_id}')

            
        # move file inside folder
        filePath = os.path.join(self.folderPath, fileName)
        with open(filePath, 'w') as f:
            json.dump(data, f)


        # update the query engine
        self.queryEngine = self.index.as_query_engine(similarity_top_k=4)


    def forgetFile(self, fileName: str) -> None:
        '''
            Removes file {fileName} from {self.folderPath} and deletes all 
            related nodes from the index.
        '''
        filePath = os.path.join(self.folderPath, fileName)
        if (os.path.isfile(filePath)):
            with open(filePath, 'r') as f:
                data = json.load(f)

                # create documents from data
                documents = SalesSchema.convertDataToDocuments(data)

                for document in documents:
                    # check if document exists inside the index
                    if (document.doc_id in self.index.ref_doc_info):
                        # finally remove document (and its nodes)
                        self.index.delete_ref_doc(document.doc_id, delete_from_docstore=True)
                        print(f'✅ Deleted document {document.doc_id}')
                    else:
                        print(f'❌ Document {document.doc_id} is not found inside the index.')

            # delete file from {self.folder}
            os.remove(filePath)
            print(f'Deleted file {filePath}')
        else:
            print(f'There is no file {fileName} inside {self.folderPath}')