+++
title = "DoesGuildHaveClaimedKeep"
api_version = "101051"
category = "Guilds"
+++

# DoesGuildHaveClaimedKeep

Checks whether a specific guild currently owns a keep.

## Signature

```lua
DoesGuildHaveClaimedKeep(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasClaimedKeep | bool | True if the guild owns a keep, false otherwise. |

## Example

```lua
if DoesGuildHaveClaimedKeep(guildId) then
    print("The guild owns a keep.")
end
