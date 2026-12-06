+++
title = "GetCraftedAbilityActiveScriptIds"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityActiveScriptIds

Returns the IDs of the currently active primary, secondary, and tertiary scripts for a specific crafted ability.

## Signature

```lua
GetCraftedAbilityActiveScriptIds(*integer* _craftedAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryScriptId | integer | The ID of the primary active script. |
| secondaryScriptId | integer | The ID of the secondary active script. |
| tertiaryScriptId | integer | The ID of the tertiary active script. |

## Example

```lua
local primaryScriptId, secondaryScriptId, tertiaryScriptId = GetCraftedAbilityActiveScriptIds(12345)
