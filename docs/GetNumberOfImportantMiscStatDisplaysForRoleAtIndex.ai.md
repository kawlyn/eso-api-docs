+++
title = "GetNumberOfImportantMiscStatDisplaysForRoleAtIndex"
api_version = "101051"
category = "General"
+++

# GetNumberOfImportantMiscStatDisplaysForRoleAtIndex

Returns the number of important miscellaneous stat displays for the role at the specified index.

## Signature

```lua
GetNumberOfImportantMiscStatDisplaysForRoleAtIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | integer |  |

## Example

```lua
local count = GetNumberOfImportantMiscStatDisplaysForRoleAtIndex(1)
