+++
title = "AddPendingGuildRank"
api_version = "101051"
category = "Guilds"
+++

# AddPendingGuildRank

Adds a guild rank to the pending list.

## Signature

```lua
AddPendingGuildRank(*integer* _rankId_, *string* _name_, *integer* _permissions_, *luaindex* _iconIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rankId | integer | The unique identifier for the rank. |
| name | string | The name of the rank. |
| permissions | integer | The permission level for the rank. |
| iconIndex | luaindex | The index of the icon for the rank. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AddPendingGuildRank(1, "Officer", 4, 1)
