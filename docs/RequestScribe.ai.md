+++
title = "RequestScribe"
api_version = "101051"
category = "General"
+++

# RequestScribe

Initiates the scribing process for a crafted ability using specified script IDs.

## Signature

```lua
RequestScribe(*integer* _craftedAbilityId_, *integer* _primaryScriptId_, *integer* _secondaryScriptId_, *integer* _tertiaryScriptId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability being scribed. |
| primaryScriptId | integer | The ID of the primary script. |
| secondaryScriptId | integer | The ID of the secondary script. |
| tertiaryScriptId | integer | The ID of the tertiary script. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local craftedAbilityId = 12345
local primaryScriptId = 67890
local secondaryScriptId = 11111
local tertiaryScriptId = 22222
RequestScribe(craftedAbilityId, primaryScriptId, secondaryScriptId, tertiaryScriptId)
