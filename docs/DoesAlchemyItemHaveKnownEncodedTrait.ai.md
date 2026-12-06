+++
title = "DoesAlchemyItemHaveKnownEncodedTrait"
api_version = "101051"
category = "General"
+++

# DoesAlchemyItemHaveKnownEncodedTrait

Checks if a reagent in the specified bag and slot has the specified encoded trait.

## Signature

```lua
DoesAlchemyItemHaveKnownEncodedTrait(*[Bag|#Bag]* _reagentBagId_, *integer* _reagentSlotIndex_, *integer* _encodedTraits_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| reagentBagId | [Bag|#Bag] | The bag ID containing the reagent. |
| reagentSlotIndex | integer | The slot index of the reagent. |
| encodedTraits | integer | The encoded traits to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isKnown | bool | True if the reagent has the trait, false otherwise. |

## Example

```lua
local hasTrait = DoesAlchemyItemHaveKnownEncodedTrait(0, 1, 12345)
