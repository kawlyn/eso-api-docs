+++
title = "GetTraitIdFromBasePotion"
api_version = "101051"
category = "General"
+++

# GetTraitIdFromBasePotion

Returns the trait ID of a base potion given its item ID.

## Signature

```lua
GetTraitIdFromBasePotion(itemId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemId | integer | The item ID of the base potion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| traitId | integer | The trait ID of the base potion. |

## Example

```lua
local traitId = GetTraitIdFromBasePotion(itemId)
