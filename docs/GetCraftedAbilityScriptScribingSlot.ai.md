+++
title = "GetCraftedAbilityScriptScribingSlot"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetCraftedAbilityScriptScribingSlot

Returns the scribing slot associated with the specified crafted ability script ID.

## Signature

```lua
GetCraftedAbilityScriptScribingSlot(*integer* _craftedAbilityScriptId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityScriptId | integer | The ID of the crafted ability script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| slot | ScribingSlot | The scribing slot associated with the script. |

## Example

```lua
local slot = GetCraftedAbilityScriptScribingSlot(scriptId)
