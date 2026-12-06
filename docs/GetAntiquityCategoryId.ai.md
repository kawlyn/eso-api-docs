+++
title = "GetAntiquityCategoryId"
api_version = "101051"
category = "General"
+++

# GetAntiquityCategoryId

Returns the category ID associated with the specified antiquity ID.

## Signature

```lua
GetAntiquityCategoryId(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryId | integer | The category ID associated with the antiquity. |

## Example

```lua
local categoryId = GetAntiquityCategoryId(antiquityId)
