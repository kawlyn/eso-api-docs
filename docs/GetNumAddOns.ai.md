+++
title = "GetNumAddOns"
api_version = "101051"
category = "General"
+++

# GetNumAddOns

Returns the total number of installed add-ons.

## Signature

```lua
GetNumAddOns()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAddOns | integer | The total number of installed add-ons. |

## Example

```lua
local numAddons = AddOnManager:GetNumAddOns()
for i = 1, numAddons do
    local name, title, author, description, enabled, state, isOutOfDate, isLibrary = AddOnManager:GetAddOnInfo(i)
end
