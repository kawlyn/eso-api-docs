+++
title = "GetCraftedAbilityIdsFromLink"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityIdsFromLink

Parses a crafted ability item link to retrieve its associated IDs.

## Signature

```lua
GetCraftedAbilityIdsFromLink(string link)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The crafted ability item link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The crafted ability ID. |
| primaryScriptId | integer | The primary script ID. |
| secondaryScriptId | integer | The secondary script ID. |
| tertiaryScriptId | integer | The tertiary script ID. |

## Example

```lua
local craftedAbilityId, primaryScriptId, secondaryScriptId, tertiaryScriptId = GetCraftedAbilityIdsFromLink(link)
