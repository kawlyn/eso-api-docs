+++
title = "GetGuildPermissionDependency"
api_version = "101051"
category = "Guilds"
+++

# GetGuildPermissionDependency

Returns the permission that depends on the specified permission at the given index.

## Signature

```lua
GetGuildPermissionDependency(*[GuildPermission|#GuildPermission]* _permission_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| permission | GuildPermission | The permission to check dependencies for. |
| index | luaindex | The index of the dependency to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| dependentPermission | GuildPermission | The permission that depends on the specified permission. |

## Example

```lua
local numDependencies = GetNumGuildPermissionDependencies(permission)
for i = 1, numDependencies do
    local dependency = GetGuildPermissionDependency(permission, i)
    if dependency >= GUILD_PERMISSION_ITERATION_BEGIN and dependency <= GUILD_PERMISSION_ITERATION_END then
        self:SetPermission(dependency, enabled)
    end
end
