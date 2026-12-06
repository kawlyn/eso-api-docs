+++
title = "GetCursorCraftedAbilityScriptId"
api_version = "101051"
category = "General"
+++

# GetCursorCraftedAbilityScriptId

Returns the script ID of the crafted ability currently on the cursor, or nil if the cursor is empty.

## Signature

```lua
GetCursorCraftedAbilityScriptId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| scriptId | integer:nilable | Returns the script ID of the crafted ability on the cursor, or nil if the cursor is empty. |

## Example

```lua
local scriptId = GetCursorCraftedAbilityScriptId()
if scriptId then
    ClearCursor()
end
