################################################################################
# Eternum-IC  ·  compat/legacy_saves.rpy
#
# Mod 1.x re-assigned some of its functions in the store after every load,
# so they ended up inside save files. Python saves functions as a reference
# by name - if the name is gone, the old save can't be loaded at all.
# These do-nothing stand-ins keep those saves loadable. The mode itself is
# taken over in core/runtime.rpy (_convert_legacy_save).
#
# Do not rename. Safe to delete once nobody plays with 1.x saves anymore.
################################################################################

init python:

    def _im_export_store_api(*args, **kwargs):
        pass

    def _im_set_mode(*args, **kwargs):
        pass

    def _im_set_override(*args, **kwargs):
        pass

    def _im_clear_override(*args, **kwargs):
        pass

    def _im_toggle_redirect(*args, **kwargs):
        pass

    def _im_apply_map_to_config(*args, **kwargs):
        pass
