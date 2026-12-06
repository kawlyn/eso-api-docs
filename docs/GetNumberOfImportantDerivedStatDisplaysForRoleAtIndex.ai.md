+++
title = "GetNumberOfImportantDerivedStatDisplaysForRoleAtIndex"
api_version = "101051"
category = "General"
+++

# GetNumberOfImportantDerivedStatDisplaysForRoleAtIndex

Returns the number of important derived stat displays for a specific role index.

## Signature

```lua
GetNumberOfImportantDerivedStatDisplaysForRoleAtIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the role to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer | The number of important derived stat displays for the role at the specified index. |

## Example

```lua
local count = GetNumberOfImportantDerivedStatDisplaysForRoleAtIndex(1)
