+++
title = "GetAlchemyResultingItemLink"
api_version = "101051"
category = "General"
+++

# GetAlchemyResultingItemLink

Returns the item link and the prospective alchemy result for a specific combination of solvent and reagents.

## Signature

```lua
GetAlchemyResultingItemLink(*[Bag|#Bag]* _solventBagId_, *integer* _solventSlotIndex_, *[Bag|#Bag]* _reagent1BagId_, *integer* _reagent1SlotIndex_, *[Bag|#Bag]* _reagent2BagId_, *integer* _reagent2SlotIndex_, *[Bag|#Bag]:nilable* _reagent3BagId_, *integer:nilable* _reagent3SlotIndex_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| solventBagId | [Bag|#Bag] | None |
| solventSlotIndex | integer | None |
| reagent1BagId | [Bag|#Bag] | None |
| reagent1SlotIndex | integer | None |
| reagent2BagId | [Bag|#Bag] | None |
| reagent2SlotIndex | integer | None |
| reagent3BagId | [Bag|#Bag]:nilable | None |
| reagent3SlotIndex | integer:nilable | None |
| linkStyle | [LinkStyle|#LinkStyle] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | None |
| prospectiveAlchemyResult | [ProspectiveAlchemyResult|#ProspectiveAlchemyResult] | None |

## Example

```lua
local itemLink, prospectiveAlchemyResult = GetAlchemyResultingItemLink(self:GetAllCraftingBagAndSlots())
