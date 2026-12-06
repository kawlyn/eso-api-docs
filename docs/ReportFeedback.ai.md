+++
title = "ReportFeedback"
api_version = "101051"
category = "General"
+++

# ReportFeedback

Submits feedback to customer service with specified impact, category, subcategory, details, description, and optional screenshot.

## Signature

```lua
ReportFeedback(*[CustomerServiceSubmitFeedbackImpacts|#CustomerServiceSubmitFeedbackImpacts]* _impact_, *[CustomerServiceSubmitFeedbackCategories|#CustomerServiceSubmitFeedbackCategories]* _category_, *[CustomerServiceSubmitFeedbackSubcategories|#CustomerServiceSubmitFeedbackSubcategories]* _subcategory_, *string* _details_, *string* _description_, *bool* _takeScreenshot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| impact | [CustomerServiceSubmitFeedbackImpacts|#CustomerServiceSubmitFeedbackImpacts] | The impact of the feedback. |
| category | [CustomerServiceSubmitFeedbackCategories|#CustomerServiceSubmitFeedbackCategories] | The category of the feedback. |
| subcategory | [CustomerServiceSubmitFeedbackSubcategories|#CustomerServiceSubmitFeedbackSubcategories] | The subcategory of the feedback. |
| details | string | The details of the feedback. |
| description | string | The description of the feedback. |
| takeScreenshot | bool | Whether to attach a screenshot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if attachScreenshot and IsScreenshotSubmissionOnCooldown() then
    ZO_Dialogs_ShowPlatformDialog("TOO_FREQUENT_BUG_SCREENSHOT")
else
    SCENE_MANAGER:ShowBaseScene()
    ReportFeedback(impactId, categoryId, subcategoryId, detailsText, descriptionText, attachScreenshot)

    if attachScreenshot then
        StartScreenshotSubmissionCooldown()
    end
end
