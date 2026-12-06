+++
title = "GetClassIndexById"
api_version = "101051"
category = "General"
+++

# GetClassIndexById

Returns the index of a class given its ID.

## Signature

```lua
GetClassIndexById(*integer* _classId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| classId | integer | The ID of the class. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex:nilable | The index of the class, or nil if the class ID is invalid. |

## Example

```lua
local classIndex = GetClassIndexById(classId)
local _, lore = GetClassInfo(classIndex)
