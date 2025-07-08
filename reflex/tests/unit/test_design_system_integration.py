import pytest

class TestDesignSystemFileUploadComponent:
    @pytest.mark.xfail(reason="Reflex bug: Box does not accept on_drag_enter event trigger, see https://reflex.dev/docs/wrapping-react/guide/#event-triggers")
    def test_fileupload_component_exists(self):
        from Validata_app.components.design_system.fileupload import FileUpload
        upload = FileUpload()
        assert upload is not None

    @pytest.mark.xfail(reason="Reflex bug: Box does not accept on_drag_enter event trigger, see https://reflex.dev/docs/wrapping-react/guide/#event-triggers")
    def test_fileupload_component_renders_with_default_props(self):
        from Validata_app.components.design_system.fileupload import FileUpload
        upload = FileUpload()
        assert upload is not None 