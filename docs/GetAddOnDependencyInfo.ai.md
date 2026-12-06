+++
title = "GetAddOnDependencyInfo"
api_version = "101051"
category = "General"
+++

# GetAddOnDependencyInfo

Retrieves information about a specific dependency of an add-on, including its name, version, and status.

## Signature

```lua
GetAddOnDependencyInfo(luaindex addOnIndex, luaindex addOnDependencyIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| addOnIndex | luaindex | The index of the add-on. |
| addOnDependencyIndex | luaindex | The index of the dependency for the specified add-on. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the dependency. |
| exists | bool | Whether the dependency exists. |
| active | bool | Whether the dependency is active. |
| minVersion | integer | The minimum version required by the dependency. |
| version | integer | The version of the dependency. |
| isLibrary | bool | Whether the dependency is a library. |

## Example

```lua
local i = 1
for j = 1, AddOnManager:GetAddOnNumDependencies(i) do
    local name, exists, active, minVersion, version, isLibrary = AddOnManager:GetAddOnDependencyInfo(i, j)
    if not active or not exists or version < minVersion then
        -- Handle dependency issue
    end
end
