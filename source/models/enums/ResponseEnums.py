from enum import Enum

class ResponseSignal(Enum):

    FILE_VALIDATED_SUCCESSFULLY = "file validated sucessfully"
    FILE_TYPE_NOT_SUPPORTED = "file type not supported"
    FILE_SIZE_EXCEEDED = "file size exceeded"
    FILE_UPLOADED_SUCCESSFULLY = "file uploaded successfully"
    FILE_UPLOADED_FAILED = "file uploaded failed"
    PROCESSING_FAILED = "processing failed"
    PROCESSING_SUCCESS = "proccessing succeded"
    