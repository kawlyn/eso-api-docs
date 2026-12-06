+++
title = "GetAntiquityCategoryName"
api_version = "101051"
category = "General"
+++

# GetAntiquityCategoryName

Returns the name of the antiquity category with the specified ID.

## Signature

```lua
GetAntiquityCategoryName(integer antiquityCategoryId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityCategoryId | integer | The ID of the antiquity category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the antiquity category. |

## Example

```lua
local name = GetAntiquityCategoryName(antiquityCategoryId)
