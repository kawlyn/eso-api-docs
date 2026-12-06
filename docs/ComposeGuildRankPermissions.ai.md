+++
title = "ComposeGuildRankPermissions"
api_version = "101051"
category = "Guilds"
+++

# ComposeGuildRankPermissions

Combines a current permissions bitmask with a specific permission flag and its enabled state to return an updated permissions bitmask.

## Signature

```lua
ComposeGuildRankPermissions(*integer* _permissions_, *integer* _permission_, *bool* _enabled_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| permissions | integer | The current permissions bitmask. |
| permission | integer | The specific permission flag to add. |
| enabled | bool | Whether the permission is enabled. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| newPermissions | integer | The resulting permissions bitmask. |

## Example

```lua
local permissions = 0
for i = 1, 3 do
    permissions = ComposeGuildRankPermissions(permissions, i, true)
end
