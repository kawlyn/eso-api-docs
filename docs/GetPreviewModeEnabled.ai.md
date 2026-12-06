+++
title = "GetPreviewModeEnabled"
api_version = "101051"
category = "General"
+++

# GetPreviewModeEnabled

Checks whether the item preview mode is currently enabled.

## Signature

```lua
GetPreviewModeEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| previewModeEnabled | bool | True if the item preview mode is enabled, otherwise false. |

## Example

```lua
if GetPreviewModeEnabled() then
    print("Preview mode is enabled.")
else
    print("Preview mode is disabled.")
end
