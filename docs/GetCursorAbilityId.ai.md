+++
title = "GetCursorAbilityId"
api_version = "101051"
category = "General"
+++

# GetCursorAbilityId

Returns the ID of the ability currently selected by the cursor.

## Signature

```lua
GetCursorAbilityId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer:nilable | The ID of the ability currently selected by the cursor. |

## Example

```lua
local abilityId = GetCursorAbilityId()
