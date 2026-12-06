+++
title = "GetCurrentHousePreviewTemplateId"
api_version = "101051"
category = "General"
+++

# GetCurrentHousePreviewTemplateId

Returns the ID of the house template currently being previewed.

## Signature

```lua
GetCurrentHousePreviewTemplateId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| houseTemplateId | integer | The ID of the house template currently being previewed. |

## Example

```lua
local currentlyPreviewedTemplateId = GetCurrentHousePreviewTemplateId()
