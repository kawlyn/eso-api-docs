+++
title = "GetCharacterNameById"
api_version = "101051"
category = "General"
+++

# GetCharacterNameById

Returns the name of the character associated with the provided character ID.

## Signature

```lua
GetCharacterNameById(*id64* _charId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| charId | id64 | The unique identifier of the character. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the character. |

## Example

```lua
local characterNameParam = GetCharacterNameById(StringToId64(GetCurrentCharacterId()))
