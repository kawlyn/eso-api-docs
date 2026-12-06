+++
title = "SetMarketProductListing"
api_version = "101051"
category = "General"
+++

# SetMarketProductListing

Sets the market product listing data on an ItemTooltip control.

## Signature

```lua
SetMarketProductListing(*integer* _marketProductId_, *luaindex:nilable* _presentationIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |
| presentationIndex | luaindex:nilable | The index of the presentation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetMarketProductListing(self:GetId(), self:GetPresentationIndex())
