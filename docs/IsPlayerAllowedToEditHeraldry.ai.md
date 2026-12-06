+++
title = "IsPlayerAllowedToEditHeraldry"
api_version = "101051"
category = "General"
+++

# IsPlayerAllowedToEditHeraldry

Checks if the player is allowed to edit the heraldry of a specific guild.

## Signature

```lua
IsPlayerAllowedToEditHeraldry(*integer* _guildIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildIndex | integer | The index of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allowed | bool | True if the player is allowed to edit the heraldry, false otherwise. |

## Example

```lua
if IsPlayerAllowedToEditHeraldry(guildId) then
    -- Logic to allow editing
end
