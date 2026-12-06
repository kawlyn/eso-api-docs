+++
title = "GetCraftedAbilityLink"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityLink

Returns a link string for a crafted ability based on the provided IDs and link style.

## Signature

```lua
GetCraftedAbilityLink(integer craftedAbilityId, integer primaryScriptId, integer secondaryScriptId, integer tertiaryScriptId, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |
| primaryScriptId | integer | The primary script ID associated with the ability. |
| secondaryScriptId | integer | The secondary script ID associated with the ability. |
| tertiaryScriptId | integer | The tertiary script ID associated with the ability. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to generate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The generated link string. |

## Example

No examples found in call sites.
