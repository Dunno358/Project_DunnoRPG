from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from . import views
#from .views import home,SignUp

urlpatterns = [
    path('', views.charGET.as_view(), name = "home"),
    path("signup/", views.SignUp.as_view(), name="signup"),
    
    path('character_detail/<int:id>/', views.CharacterDetails.as_view(), name='character_detail'),
    path('character_detail/<int:char_id>/changedur-<int:item_id>', views.change_item_durability, name='change_item_durability'),
    path('character_detail/<int:char_id>/change-coins', views.change_coins, name='change_coins'),
    path('character_detail/<int:char_id>/end-round', views.end_round_infight, name='end_round_infight'),
    path('character_detail/<int:char_id>/add-effect', views.add_character_effect, name='add_character_effect'),
    path('character_detail/<int:char_id>/effects/<int:effect_id>/time', views.change_character_effect_time, name='change_character_effect_time'),
    path('character_detail/<int:char_id>/effects/<int:effect_id>/remove', views.remove_character_effect, name='remove_character_effect'),
    path('character_detail/<int:char_id>/change-action-amount', views.change_action_amount, name='change_action_amount'),
    path('character_detail/<int:char_id>/change-counter/<str:counter_field>', views.change_counter, name='change_counter'),
    path('character_detail/<int:char_id>/change-health', views.change_health, name='change_health'),
    path('character_detail/<int:char_id>/change-barrier', views.change_barrier, name='change_barrier'),
    path('character_detail/<int:char_id>/change-food-water/<str:stat_type>', views.change_food_water, name='change_food_water'),
    path('character_detail/<int:char_id>/add-exp', views.add_exp, name='add_exp'),
    path('character_detail/<int:char_id>/use-skill/<int:skill_id>', views.char_use_skill, name='use_skill'),
    path('character_detail/<int:char_id>/change-skill-uses/<int:skill_id>', views.change_skill_uses, name='change_skill_uses'),
    path('character_detail/<int:char_id>/move_eq-<int:item_id>', views.MoveItemToEq.as_view(), name='move_item_to_eq'),
    path('character_detail/<int:char_id>/confirm-attack', views.confirm_attack, name='confirm_attack'),
    path('character_detail/<int:char_id>/confirm-parry', views.confirm_parry, name='confirm_parry'),
    path('character_detail/<int:char_id>/confirm-dodge', views.confirm_dodge, name='confirm_dodge'),
    path('character_detail/<int:char_id>/reload/<int:item_id>', views.reload_weapon, name='reload_weapon'),
    path('character_detail/<int:char_id>/take_dur-<int:item_id>', views.TakeItemDurFromAttack.as_view(), name='take_attack_dur_from_item'),
    path('character_detail/<int:char_id>/take_ammo-<int:item_id>-<int:item_amount>', views.TakeAmmoFromAttack.as_view(), name='take_ammo_from_attack'),
    path('character_detail/<int:char_id>/calculate_hit', views.calculateGettingHit.as_view(), name='calculate_getting_hit'),
    path('character_detail/<int:char_id>/<int:item_id>;<str:place>', views.char_wear_item, name='wear_item'),
    path('character_detail/<int:char_id>/<int:it1_id>-<int:it2_id>', views.char_swap_item, name='swap_item'),
    path('character_detail/<int:char_id>/swap_side/<str:hand>', views.swap_side_to_hand, name='swap_side'),
    path('character_detail/<int:char_id>/swap_side/<str:place>/<str:hand>', views.swap_side_to_hand, name='swap_belt_to_hand'),
    path('character_detail/<int:char_id>/move-side/<int:item_id>', views.move_hand_item_to_side, name='move_hand_item_to_side'),
    path('character_detail/<int:char_id>/change_fight', views.enter_or_leave_fight, name='enter_or_leave_fight'),
    path('character_detail/<int:char_id>/dismiss-fight-summary', views.dismiss_fight_summary, name='dismiss_fight_summary'),
    path('character_add', views.AddCharacterView.as_view(), name="character_add"),
    path('character_add/create/missing-name', views.missing_character_name, name="character_create_missing_name"),
    path('character_add/create/<name>/<char_class>/<race>/<type>/<owner>/<exp>', views.create_character, name="character_create"),
    path('character_add_skills/<id>/', views.EditCharacterView.as_view(), name="character_add_skills"),
    
    path('skills/', views.Skills.as_view(), name='skills'),
    path('skills/<id>/', views.SkillDetail.as_view(), name='skill_detail'),
    
    path('character_add_skills/<char_id>/delete/<skill_id>', views.skill_delete, name='skill_delete'),
    path('character_add_skills/<char_id>/upgrade/<skill_id>', views.skill_upgrade, name='skill_upgrade'),
    path('character_add_skills/<char_id>/downgrade/<skill_id>', views.skill_downgrade, name='skill_downgrade'),
    path('character_add_skills/<char_id>/add/<skill_id>/<lvl>', views.skill_add, name='skill_add'),
    
    path('character_add_skills/<int:char_id>/up/<str:stat>', views.UpgradeCharacterStats.as_view(), name='stat-upgrade'),
    path('character_add_skills/<int:char_id>/down/<str:stat>', views.DowngradeCharacterStats.as_view(), name='stat-downgrade'),
    path('character_add_skills/<int:char_id>/change_owner', views.char_change_owner, name='char_change_owner'),
    path('character_add_skills/<int:char_id>/change_adv', views.change_char_details, name='change_char_details'),

    path('char-delete/<int:char_id>', views.DeleteCharacter.as_view(), name='delete_character'),
    path('char-archive/<int:char_id>', views.ArchiveCharacter.as_view(), name='archive_character'),
    path('char-copy/<int:char_id>', views.CopyCharacter.as_view(), name='copy_character'),
    
    path('items/ch<int:char_id>', views.ItemsView.as_view(), name='items'),
    path('items/<int:char_id>del<str:obj_id>-<int:amount>', views.del_eq_item, name='del_eq_item'),
    path('items/sell<str:item_id>;<int:char_id>;<int:mod>;<int:amount>', views.sell_item, name='sell_item'),
    path('items/ch<int:char_id>/add', views.add_inventory_item, name='add_inventory_item'),
    path('items/ch<int:char_id>/transfer', views.InventoryTransferView.as_view(), name='give_item'),
    path('items/<int:id>', views.ItemDetailView.as_view(), name='item_detail'),
    path('items/useItem-<int:id>-<int:char_id>', views.useItem.as_view(), name='use_item'),
    
    path('guest/', views.log_as_guest, name='log_as_guest'),
    path('gmpanel/', views.GMPanel.as_view(), name='gm_panel'),
    path('gmpanel/end_round', views.end_round, name='end_round'),
    path('gmpanel/add_effect', views.AddEffect.as_view(), name='add_effect'),
    path('gmpanel/notes', views.save_gm_notes, name='save_gm_notes'),
    path('gmpanel/add_mutation', views.add_mutation, name='add_mutation'),
    path('gmpanel/set_chapter', views.set_current_chapter, name='set_current_chapter'),
    path('gmpanel/reset-skills/<str:mode>', views.reset_skills, name='reset_skills'),
    path('gmpanel/reset_portal', views.reset_portal, name='reset_portal'),
    
    path('info/', views.Info.as_view(), name='info'),
    path('info/story/', views.InfoStory.as_view(), name='info_story'),
    path('info/story/contents/', views.InfoStory.as_view(), {'contents': True}, name='info_story_contents'),
    path('info/story/<int:page>/', views.InfoStory.as_view(), name='info_story'),
    path('info/lore/', views.InfoLore.as_view(), name='info_lore'),
    path('info/lore/contents/', views.InfoLore.as_view(), {'contents': True}, name='info_lore_contents'),
    path('info/lore/chapter/<str:chapter>/', views.InfoLore.as_view(), name='info_lore_chapter'),
    path('info/mechanics/', views.InfoMechanics.as_view(), name='info_mechanics'),
    path('info/mechanics/contents/', views.InfoMechanics.as_view(), {'contents': True}, name='info_mechanics_contents'),
    path('info/mechanics/chapter/<str:chapter>/', views.InfoMechanics.as_view(), name='info_mechanics_chapter'),
    path('info/application/', views.InfoApplication.as_view(), name='info_application'),
    path('info/application/contents/', views.InfoApplication.as_view(), {'contents': True}, name='info_application_contents'),
    path('info/application/chapter/<str:chapter>/', views.InfoApplication.as_view(), name='info_application_chapter'),
    path('info/acc-rules/', views.AccRules.as_view(), name='info_acc_rules'),
    path('city/', views.CityView.as_view(), name='city_view'),
    path('city/change-visiting', views.change_visiting_city, name='change_visiting_city'),
    path('city/buyitem-<int:item_id>-<int:character_id>-<int:amount>', views.BuyItem.as_view(), name='buy_item'),
    path('city/orderitem-<int:item_id>-<int:character_id>-<int:amount>', views.OrderTavernItem.as_view(), name='order_tavern_item'),
    path('city/heal-<int:char_id>', views.heal_character, name='heal_character'),
    path('city/fixitem', views.fix_item, name='fix_item'),
    path('makerequest/<int:char_id>;<str:model>;<str:objects_model>;<int:object1_id>;<int:object2_id>;<str:field>;<str:title>;<str:to_reverse>;<int:amount>', views.makeRequest.as_view(), name='make_request'),
    path('gmpanel/rq<int:rq_id>-<int:status>-<int:all>', views.RequestHandling.as_view(), name='handling_request'),
    
    path('info/classes/<int:id>', views.ClassView.as_view(), name='class_info'),
    path('info/classes/', views.ClassesView.as_view(), name='classes'),
    
    path('info/races/<int:id>', views.RaceView.as_view(), name='race_info'),
    path('info/races/', views.RacesView.as_view(), name='races'),
    path('info/images/<int:id>/preview', views.image_preview, name='image_preview'),
    path('info/images/<int:id>/toggle-visible', views.toggle_image_visible, name='toggle_image_visible'),
    path('info/images/', views.ImagesView.as_view(), name='images'),

    path('info/effects/', views.InfoEffects.as_view(), name='info_effects'),
    
    path('update_field/<int:id>', views.update_field, name='update_field')
]

urlpatterns = format_suffix_patterns(urlpatterns)

handler404 = "DunnoRPG.views.view_404"
