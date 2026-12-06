+++
title = "IsCurrentHouseListed"
api_version = "101051"
category = "General"
+++

# IsCurrentHouseListed

Checks if the current house is listed in House Tours.

## Signature

```lua
IsCurrentHouseListed()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isListed | bool | True if the current house is listed in House Tours, otherwise false. |

## Example

```lua
if IsCurrentHouseListed() then
    -- The house is listed in House Tours
end
