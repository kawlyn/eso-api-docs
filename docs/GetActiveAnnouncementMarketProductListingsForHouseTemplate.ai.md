+++
title = "GetActiveAnnouncementMarketProductListingsForHouseTemplate"
api_version = "101051"
category = "General"
+++

# GetActiveAnnouncementMarketProductListingsForHouseTemplate

Retrieves a list of active market product listings associated with a specific house template ID.

## Signature

```lua
GetActiveAnnouncementMarketProductListingsForHouseTemplate(*integer* _houseTemplateId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| houseTemplateId | integer | The ID of the house template to query listings for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |
| presentationIndex | luaindex | The index of the presentation. |

## Example

```lua
local listings = GetActiveAnnouncementMarketProductListingsForHouseTemplate(houseTemplateId)
