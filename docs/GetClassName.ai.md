+++
title = "GetClassName"
api_version = "101051"
category = "General"
+++

# GetClassName

Returns the localized name of a class based on the provided gender and class ID.

## Signature

```lua
GetClassName(*[Gender|#Gender]* _gender_, *integer* _classId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| gender | [Gender|#Gender] | The gender of the class. |
| classId | integer | The ID of the class. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| className | string | The localized name of the class. |

## Example

```lua
local className = GetClassName(GENDER_MALE, CLASS_KNIGHT)
print(className)
