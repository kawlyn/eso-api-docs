+++
title = "IsHouseToursSearchOnCooldown"
api_version = "101051"
category = "General"
+++

# IsHouseToursSearchOnCooldown

Returns a boolean indicating whether the house tours search is currently on cooldown.

## Signature

```lua
IsHouseToursSearchOnCooldown()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isOnCooldown | bool | Indicates whether the house tours search is currently on cooldown. |

## Example

```lua
if not IsHouseToursSearchOnCooldown() then
    -- Logic to allow search
end
