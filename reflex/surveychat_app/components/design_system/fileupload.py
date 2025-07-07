import reflex as rx
from typing import Optional, List
import logging

class FileUploadState(rx.State):
    files: List[str] = []
    is_dragging: bool = False
    
    def handle_file_upload(self, files: List[rx.UploadFile]):
        logging.info(f"FileUploadState.handle_file_upload: received {len(files)} files")
        self.files = [file.name for file in files]
        logging.info(f"FileUploadState.handle_file_upload: file names: {self.files}")
        return files
    
    def set_dragging(self, dragging: bool):
        logging.info(f"FileUploadState.set_dragging: {dragging}")
        self.is_dragging = dragging

def FileUpload(
    on_change: Optional[any] = None,
    accept: Optional[str] = None,
    multiple: bool = False,
    disabled: bool = False,
    class_name: str = "",
    **kwargs
) -> rx.Component:
    state = FileUploadState
    # Only pass on_change to rx.upload, not to any children or Box
    upload_kwargs = dict(
        accept=accept,
        multiple=multiple,
        disabled=disabled,
        on_drag_enter=lambda: state.set_dragging(True),
        on_drag_leave=lambda: state.set_dragging(False),
        class_name=f"file-upload {class_name}".strip(),
    )
    if on_change is not None:
        upload_kwargs['on_change'] = on_change
    else:
        upload_kwargs['on_change'] = state.handle_file_upload
    upload_kwargs.update(kwargs)
    return rx.upload(**upload_kwargs) 