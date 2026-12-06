+++
title = "GetNumGuildPermissionDependencies"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildPermissionDependencies

Returns the number of permissions that depend on the specified permission.

## Signature

```lua
GetNumGuildPermissionDependencies(*[GuildPermission|#GuildPermission]* _permission_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| permission | GuildPermission | The permission to check for dependencies. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numDependencies | integer | The number of dependencies for the specified permission. |

## Example

```lua
local numDependencies = GetNumGuildPermissionDependencies(permission)
for i = 1, numDependencies do
    local dependency = GetGuildPermissionDependency(permission, i)
end
