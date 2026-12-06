+++
title = "GetGuiHidden"
api_version = "101051"
category = "General"
+++

# GetGuiHidden

Checks whether the specified GUI context is currently hidden.

## Signature

```lua
GetGuiHidden(*string* _guiName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guiName | string | The name of the GUI context to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hidden | bool | True if the GUI is hidden, false otherwise. |

## Example

```lua
if GetGuiHidden("internal_ingame") then
    SetGuiHidden("internal_ingame", false)
end
