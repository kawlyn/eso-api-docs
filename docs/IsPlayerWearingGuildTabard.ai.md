+++
title = "IsPlayerWearingGuildTabard"
api_version = "101051"
category = "Guilds"
+++

# IsPlayerWearingGuildTabard

Checks whether the player currently has a guild tabard equipped.

## Signature

```lua
IsPlayerWearingGuildTabard()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isWearingGuildTabard | bool | True if the player is wearing a guild tabard, false otherwise. |

## Example

```lua
if IsPlayerWearingGuildTabard() then
    d("Warning: You are wearing a guild tabard.")
end
