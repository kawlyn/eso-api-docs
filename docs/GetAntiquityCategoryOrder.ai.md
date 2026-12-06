+++
title = "GetAntiquityCategoryOrder"
api_version = "101051"
category = "General"
+++

# GetAntiquityCategoryOrder

Retrieves the display order of an antiquity category based on its ID.

## Signature

```lua
GetAntiquityCategoryOrder(integer antiquityCategoryId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityCategoryId | integer | The ID of the antiquity category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| order | integer | The order value of the category. |

## Example

```lua
local categoryOrder = GetAntiquityCategoryOrder(antiquityCategoryId)
