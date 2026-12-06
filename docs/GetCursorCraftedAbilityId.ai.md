+++
title = "GetCursorCraftedAbilityId"
api_version = "101051"
category = "General"
+++

# GetCursorCraftedAbilityId

Returns the ID of the crafted ability currently on the cursor.

## Signature

```lua
GetCursorCraftedAbilityId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer:nilable | The ID of the crafted ability currently on the cursor, or nil if none. |

## Example

```lua
local craftedAbilityId = GetCursorCraftedAbilityId()
if craftedAbilityId then
    ClearCursor()
end
