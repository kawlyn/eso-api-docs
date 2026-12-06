+++
title = "IsEnlightenedAvailableForCharacter"
api_version = "101051"
category = "General"
+++

# IsEnlightenedAvailableForCharacter

Checks whether the Enlightened system is available for the current character.

## Signature

```lua
IsEnlightenedAvailableForCharacter()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| availableForCharacter | bool | True if the Enlightened system is available for the character, false otherwise. |

## Example

```lua
if IsEnlightenedAvailableForCharacter() then
    print("Enlightened system is available.")
end
