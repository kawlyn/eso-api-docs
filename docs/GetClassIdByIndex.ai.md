+++
title = "GetClassIdByIndex"
api_version = "101051"
category = "General"
+++

# GetClassIdByIndex

Returns the class ID for the class at the specified index.

## Signature

```lua
GetClassIdByIndex(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the class to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| classId | integer | The ID of the class at the specified index. |

## Example

```lua
local numClasses = GetNumClasses()
for classIndex = 1, numClasses do
    local classId = GetClassIdByIndex(classIndex)
    print("Class ID at index " .. classIndex .. " is " .. classId)
end
