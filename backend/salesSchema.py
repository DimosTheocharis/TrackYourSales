from jsonschema import validate, FormatChecker
from llama_index.core import Document
from typing import List

class SalesSchema(object):
    schema = {
        "type": "object",
        "properties": {
            "day": {
                "type": "string",
                "enum": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            },
            "date": {
                "type": "string",
                "format": "date"
            },
            "transactions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "totalPrice": {"type": "number"},
                        "employee": {"type": "string"},
                        "time": {
                            "type": "string",
                            "format": "time"
                        },
                        "goods": {
                            "type": "array",
                            "items": {"type": "string"}
                        }
                    }
                }
            }
        }
    }


    @staticmethod
    def validate(data):
        return validate(data, SalesSchema.schema, format_checker=FormatChecker())
    
    @staticmethod
    def convertDataToDocuments(data) -> List[Document]:
        '''
            Splits the information of given {data} into llama index Documents.
            The result documents contain all the important information of data.
            The text of the documents should be readble by a human (plain text)

            @param data: should conforms to Schema
        '''
        result = []
        for transaction in data['transactions']:
            documentText = f"On {data['day']} {data['date']} {transaction['time']}, the items: [{', '.join(transaction['goods'])}] were sold for a total amount of {transaction['totalPrice']}€. The transaction was carried out by {transaction['employee']}"

            documentId = f'{data['date']} {transaction['time']}'

            document = Document(
                text=documentText,
                id_=documentId               
            )

            result.append(document)

        return result
        