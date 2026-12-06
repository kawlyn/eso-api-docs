+++
title = "GetAddOnNumDependencies"
api_version = "101051"
category = "General"
+++

# GetAddOnNumDependencies

Returns the number of dependencies for the specified add-on.

## Signature

```lua
GetAddOnNumDependencies(addOnIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| addOnIndex | luaindex | The index of the add-on to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numDependencies | integer | The number of dependencies for the specified add-on. |

## Example

```lua
local numDeps = GetAddOnNumDependencies(addOnIndex)
