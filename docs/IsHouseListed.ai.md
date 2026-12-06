+++
title = "IsHouseListed"
api_version = "101051"
category = "General"
+++

# IsHouseListed

Returns true if the specified house is listed for House Tours.

## Signature

```lua
IsHouseListed(houseId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseId | integer | The ID of the house to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isListed | bool | True if the house is listed, false otherwise. |

## Example

```lua
local houseId = 12345
if IsHouseListed(houseId) then
    -- Logic for when the house is listed
end
