+++
title = "GetNumberOfVengeanceRolesAvailableToPlayer"
api_version = "101051"
category = "General"
+++

# GetNumberOfVengeanceRolesAvailableToPlayer

Returns the number of vengeance roles available to the player.

## Signature

```lua
GetNumberOfVengeanceRolesAvailableToPlayer()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer | The number of vengeance roles available to the player. |

## Example

```lua
local numLoadouts = GetNumberOfVengeanceRolesAvailableToPlayer()
for i = 1, numLoadouts do
    print("Loadout " .. i)
end
