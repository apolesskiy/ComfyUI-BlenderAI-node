import bpy
from .words_collection import words
from ..translations import ctxt


class PasteClipboardToMLT(bpy.types.Operator):
    bl_idname = "sdn.paste_clipboard_to_mlt"
    bl_label = "Paste Clipboard"
    bl_description = "Paste clipboard to multiline text"
    bl_translation_context = ctxt
    socket_name: bpy.props.StringProperty()

    def execute(self, context):
        clipboard = bpy.context.window_manager.clipboard
        if not clipboard:
            self.report({"ERROR"}, "Clipboard is empty")
            return {"FINISHED"}
        node = context.active_node
        setattr(node, self.socket_name, clipboard)
        return {"FINISHED"}
