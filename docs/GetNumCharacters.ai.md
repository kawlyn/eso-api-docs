+++
title = "GetNumCharacters"
api_version = "101051"
category = "General"
+++

# GetNumCharacters

Returns the number of characters associated with the current account or context.

## Signature

```lua
GetNumCharacters()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCharacters | integer | The number of characters. |

## Example

```lua
if GetNumCharacters() == 0 then
    ZO_PregameStateManager_SetState("CharacterCreate")
end
