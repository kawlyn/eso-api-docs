+++
title = "GetRunesForItemIdIfKnown"
api_version = "101051"
category = "General"
+++

# GetRunesForItemIdIfKnown

Returns the IDs of the potency, essence, and aspect runes for a given item if the player knows them.

## Signature

```lua
GetRunesForItemIdIfKnown(*integer* _itemId_, *integer* _materialItemId_, *[ItemQuality|#ItemQuality]* _itemQuality_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The ID of the item to check. |
| materialItemId | integer | The ID of the material associated with the item. |
| itemQuality | [ItemQuality|#ItemQuality] | The quality of the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| potencyRuneId | integer:nilable | The ID of the potency rune, or nil if unknown. |
| essenceRuneId | integer:nilable | The ID of the essence rune, or nil if unknown. |
| aspectRuneId | integer:nilable | The ID of the aspect rune, or nil if unknown. |

## Example

```lua
local potencyRune, essenceRune, aspectRune = GetRunesForItemIdIfKnown(itemId, materialItemId, itemQuality)
