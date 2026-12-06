+++
title = "DoesPlayerHaveRunesForEnchanting"
api_version = "101051"
category = "General"
+++

# DoesPlayerHaveRunesForEnchanting

Checks whether the player possesses the specified aspect, essence, and potency rune items.

## Signature

```lua
DoesPlayerHaveRunesForEnchanting(*integer* _aspectItemId_, *integer* _essenceItemId_, *integer* _potencyItemId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| aspectItemId | integer | The item ID of the aspect rune. |
| essenceItemId | integer | The item ID of the essence rune. |
| potencyItemId | integer | The item ID of the potency rune. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRunes | bool | True if the player possesses all three rune items, false otherwise. |

## Example

```lua
if DoesPlayerHaveRunesForEnchanting(questRunes.aspect, questRunes.essence, questRunes.potency) then
    -- Logic to handle having the required runes
end
