+++
title = "HousingEditorIsSurfaceDragModeEnabled"
api_version = "101051"
category = "General"
+++

# HousingEditorIsSurfaceDragModeEnabled

Returns whether surface drag mode is enabled in the housing editor.

## Signature

```lua
HousingEditorIsSurfaceDragModeEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| enabled | bool | Indicates whether surface drag mode is enabled. |

## Example

```lua
if HousingEditorIsSurfaceDragModeEnabled() then
    KEYBIND_STRIP:RemoveKeybindButtonGroup(self.pushAndPullVisibleKeybindGroup)
    KEYBIND_STRIP:AddKeybindButtonGroup(self.pushAndPullEtherealKeybindGroup)
else
    KEYBIND_STRIP:RemoveKeybindButtonGroup(self.pushAndPullEtherealKeybindGroup)
end
