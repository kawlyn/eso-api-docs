+++
title = "GetGuildRankListUpIcon"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRankListUpIcon

Retrieves the texture name for the up icon of a guild rank list item based on the provided icon index.

## Signature

```lua
GetGuildRankListUpIcon(luaindex iconIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| iconIndex | luaindex | The index of the icon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name for the up icon. |

## Example

```lua
GetControl(self.control, "Icon"):SetTexture(GetGuildRankListUpIcon(self.iconIndex))
