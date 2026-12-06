+++
title = "IsMacUI"
api_version = "101051"
category = "General"
+++

# IsMacUI

Returns a boolean indicating whether the current UI platform is Mac.

## Signature

```lua
IsMacUI()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isMacUI | bool | Returns `true` if the current UI platform is Mac, otherwise `false`. |

## Example

```lua
if IsMacUI() then
    -- Handle Mac-specific logic
end
