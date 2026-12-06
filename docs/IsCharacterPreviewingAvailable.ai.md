+++
title = "IsCharacterPreviewingAvailable"
api_version = "101051"
category = "General"
+++

# IsCharacterPreviewingAvailable

Checks whether the character preview feature is currently available to use.

## Signature

```lua
IsCharacterPreviewingAvailable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canPreview | bool | True if the character preview feature is available, false otherwise. |

## Example

```lua
if IsCharacterPreviewingAvailable() then
    self:ApplyOrBuffer()
    PlaySound(SOUNDS.MARKET_PREVIEW_SELECTED)
end
