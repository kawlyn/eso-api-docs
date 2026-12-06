+++
title = "IsPlayerInRaidStagingArea"
api_version = "101051"
category = "General"
+++

# IsPlayerInRaidStagingArea

Returns true if the player is currently in a raid staging area.

## Signature

```lua
IsPlayerInRaidStagingArea()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInRaidStagingArea | bool | True if the player is in a raid staging area, false otherwise. |

## Example

```lua
if IsPlayerInRaidStagingArea() then
    print("Player is in raid staging area.")
end
