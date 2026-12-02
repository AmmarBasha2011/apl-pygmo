"""مولّد تلقائياً — مكتبة pygmo لـ APL.

تحسين متوازٍ.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygmo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGMO_FUNCS = {
    "بايغمو_بلوتينج_بلوت_نون_دوميناتيد_فرونتس": "pygmo.plotting.plot_non_dominated_fronts",
    "بايغمو_جلب_سيرياليزاتيون_باكيند": "pygmo.get_serialization_backend",
    "بايغمو_ضبط_سيرياليزاتيون_باكيند": "pygmo.set_serialization_backend",
    "بايغمو_كور_ارتشيبيلاجو": "pygmo.core.archipelago",
    "بايغمو_كور_ارتشيبيلاجو_انتظار": "pygmo.core.archipelago.wait",
    "بايغمو_كور_ارتشيبيلاجو_انتظار_تشيك": "pygmo.core.archipelago.wait_check",
    "بايغمو_كور_ارتشيبيلاجو_بوش_باك": "pygmo.core.archipelago.push_back",
    "بايغمو_كور_ارتشيبيلاجو_جلب_تشامبيونس_ف": "pygmo.core.archipelago.get_champions_f",
    "بايغمو_كور_ارتشيبيلاجو_جلب_تشامبيونس_كس": "pygmo.core.archipelago.get_champions_x",
    "بايغمو_كور_ارتشيبيلاجو_جلب_توبولوجي": "pygmo.core.archipelago.get_topology",
    "بايغمو_كور_ارتشيبيلاجو_جلب_ميجراتيون_سجل": "pygmo.core.archipelago.get_migration_log",
    "بايغمو_كور_ارتشيبيلاجو_جلب_ميجراتيون_نوع": "pygmo.core.archipelago.get_migration_type",
    "بايغمو_كور_ارتشيبيلاجو_جلب_ميجرانت_هاندلينج": "pygmo.core.archipelago.get_migrant_handling",
    "بايغمو_كور_ارتشيبيلاجو_جلب_ميجرانتس_دب": "pygmo.core.archipelago.get_migrants_db",
    "بايغمو_كور_ارتشيبيلاجو_ضبط_توبولوجي": "pygmo.core.archipelago.set_topology",
    "بايغمو_كور_ارتشيبيلاجو_ضبط_ميجراتيون_نوع": "pygmo.core.archipelago.set_migration_type",
    "بايغمو_كور_ارتشيبيلاجو_ضبط_ميجرانت_هاندلينج": "pygmo.core.archipelago.set_migrant_handling",
    "بايغمو_كور_ارتشيبيلاجو_ضبط_ميجرانتس_دب": "pygmo.core.archipelago.set_migrants_db",
    "بايغمو_كور_افتراضي_بف": "pygmo.core.default_bfe",
    "بايغمو_كور_اكلي": "pygmo.core.ackley",
    "بايغمو_كور_اكلي_بيست_كنون": "pygmo.core.ackley.best_known",
    "بايغمو_كور_الجوريثم": "pygmo.core.algorithm",
    "بايغمو_كور_الجوريثم_جلب_اسم": "pygmo.core.algorithm.get_name",
    "بايغمو_كور_الجوريثم_جلب_ثريد_سافيتي": "pygmo.core.algorithm.get_thread_safety",
    "بايغمو_كور_الجوريثم_جلب_يكسترا_معلومات": "pygmo.core.algorithm.get_extra_info",
    "بايغمو_كور_الجوريثم_ضبط_سيد": "pygmo.core.algorithm.set_seed",
    "بايغمو_كور_الجوريثم_ضبط_فيربوسيتي": "pygmo.core.algorithm.set_verbosity",
    "بايغمو_كور_الجوريثم_يس": "pygmo.core.algorithm.is_",
    "بايغمو_كور_الجوريثم_يس_ستوتشاستيك": "pygmo.core.algorithm.is_stochastic",
    "بايغمو_كور_الجوريثم_يفولف": "pygmo.core.algorithm.evolve",
    "بايغمو_كور_الجوريثم_يكستراكت": "pygmo.core.algorithm.extract",
    "بايغمو_كور_الجوريثم_يملك_ضبط_سيد": "pygmo.core.algorithm.has_set_seed",
    "بايغمو_كور_الجوريثم_يملك_ضبط_فيربوسيتي": "pygmo.core.algorithm.has_set_verbosity",
    "بايغمو_كور_بروبليم": "pygmo.core.problem",
    "بايغمو_كور_بروبليم_باتش_فيتنيس": "pygmo.core.problem.batch_fitness",
    "بايغمو_كور_بروبليم_جرادينت": "pygmo.core.problem.gradient",
    "بايغمو_كور_بروبليم_جرادينت_سبارسيتي": "pygmo.core.problem.gradient_sparsity",
    "بايغمو_كور_بروبليم_جلب_باوندس": "pygmo.core.problem.get_bounds",
    "بايغمو_كور_بروبليم_جلب_جيفالس": "pygmo.core.problem.get_gevals",
    "بايغمو_كور_بروبليم_جلب_فيفالس": "pygmo.core.problem.get_fevals",
    "بايغمو_كور_بروبليم_جلب_لب": "pygmo.core.problem.get_lb",
    "بايغمو_كور_بروبليم_جلب_نف": "pygmo.core.problem.get_nf",
    "بايغمو_كور_بروبليم_جلب_نك": "pygmo.core.problem.get_nc",
    "بايغمو_كور_بروبليم_جلب_نكس": "pygmo.core.problem.get_ncx",
    "بايغمو_كور_بروبليم_جلب_نكس_2": "pygmo.core.problem.get_nx",
    "بايغمو_كور_بروبليم_جلب_نوبج": "pygmo.core.problem.get_nobj",
    "بايغمو_كور_بروبليم_جلب_نيك": "pygmo.core.problem.get_nec",
    "بايغمو_كور_بروبليم_جلب_نيك_2": "pygmo.core.problem.get_nic",
    "بايغمو_كور_بروبليم_جلب_نيكس": "pygmo.core.problem.get_nix",
    "بايغمو_كور_بروبليم_جلب_هيفالس": "pygmo.core.problem.get_hevals",
    "بايغمو_كور_بروبليم_جلب_وب": "pygmo.core.problem.get_ub",
    "بايغمو_كور_بروبليم_فيتنيس": "pygmo.core.problem.fitness",
    "بايغمو_كور_بروبليم_فيسيبيليتي_ف": "pygmo.core.problem.feasibility_f",
    "بايغمو_كور_بروبليم_فيسيبيليتي_كس": "pygmo.core.problem.feasibility_x",
    "بايغمو_كور_بروبليم_هيسيانس": "pygmo.core.problem.hessians",
    "بايغمو_كور_بروبليم_هيسيانس_سبارسيتي": "pygmo.core.problem.hessians_sparsity",
    "بايغمو_كور_بروبليم_يس": "pygmo.core.problem.is_",
    "بايغمو_كور_بروبليم_يكستراكت": "pygmo.core.problem.extract",
    "بايغمو_كور_بروبليم_يملك_باتش_فيتنيس": "pygmo.core.problem.has_batch_fitness",
    "بايغمو_كور_بروبليم_يملك_جرادينت": "pygmo.core.problem.has_gradient",
    "بايغمو_كور_بروبليم_يملك_جرادينت_سبارسيتي": "pygmo.core.problem.has_gradient_sparsity",
    "بايغمو_كور_بروبليم_يملك_هيسيانس": "pygmo.core.problem.has_hessians",
    "بايغمو_كور_بروبليم_يملك_هيسيانس_سبارسيتي": "pygmo.core.problem.has_hessians_sparsity",
    "بايغمو_كور_بروبليم_ينكريمينت_فيفالس": "pygmo.core.problem.increment_fevals",
    "بايغمو_كور_بسو": "pygmo.core.pso",
    "بايغمو_كور_بسو_جين": "pygmo.core.pso_gen",
    "بايغمو_كور_بف": "pygmo.core.bfe",
    "بايغمو_كور_بف_ابروكس": "pygmo.core.bf_approx",
    "بايغمو_كور_بف_فبراس": "pygmo.core.bf_fpras",
    "بايغمو_كور_بف_يس": "pygmo.core.bfe.is_",
    "بايغمو_كور_بف_يكستراكت": "pygmo.core.bfe.extract",
    "بايغمو_كور_بوبولاتيون": "pygmo.core.population",
    "بايغمو_كور_بوبولاتيون_بوش_باك": "pygmo.core.population.push_back",
    "بايغمو_كور_بوبولاتيون_بيست_يدكس": "pygmo.core.population.best_idx",
    "بايغمو_كور_بوبولاتيون_جلب_ID": "pygmo.core.population.get_ID",
    "بايغمو_كور_بوبولاتيون_جلب_ف": "pygmo.core.population.get_f",
    "بايغمو_كور_بوبولاتيون_جلب_كس": "pygmo.core.population.get_x",
    "بايغمو_كور_بوبولاتيون_ضبط_كس": "pygmo.core.population.set_x",
    "بايغمو_كور_بوبولاتيون_ضبط_كسف": "pygmo.core.population.set_xf",
    "بايغمو_كور_بوبولاتيون_عشوائي_ديسيسيون_فيكتور": "pygmo.core.population.random_decision_vector",
    "بايغمو_كور_بوبولاتيون_ورست_يدكس": "pygmo.core.population.worst_idx",
    "بايغمو_كور_بي_كولوني": "pygmo.core.bee_colony",
    "بايغمو_كور_بي_كولوني_جلب_سجل": "pygmo.core.bee_colony.get_log",
    "بايغمو_كور_بي_كولوني_جلب_سيد": "pygmo.core.bee_colony.get_seed",
    "بايغمو_كور_ترانسلات": "pygmo.core.translate",
    "بايغمو_كور_توبولوجي": "pygmo.core.topology",
    "بايغمو_كور_توبولوجي_إلى_نيتوركس": "pygmo.core.topology.to_networkx",
    "بايغمو_كور_توبولوجي_جلب_كونيكتيونس": "pygmo.core.topology.get_connections",
    "بايغمو_كور_توبولوجي_يس": "pygmo.core.topology.is_",
    "بايغمو_كور_توبولوجي_يكستراكت": "pygmo.core.topology.extract",
    "بايغمو_كور_ثريد_بف": "pygmo.core.thread_bfe",
    "بايغمو_كور_ثريد_سافيتي": "pygmo.core.thread_safety",
    "بايغمو_كور_ثريد_يسلاند": "pygmo.core.thread_island",
    "بايغمو_كور_جاكو": "pygmo.core.gaco",
    "بايغمو_كور_جريوانك": "pygmo.core.griewank",
    "بايغمو_كور_جو": "pygmo.core.gwo",
    "بايغمو_كور_جولومب_رولير": "pygmo.core.golomb_ruler",
    "بايغمو_كور_دتلز": "pygmo.core.dtlz",
    "بايغمو_كور_دتلز_ب_ديستانك": "pygmo.core.dtlz.p_distance",
    "بايغمو_كور_دتلز_بلوت": "pygmo.core.dtlz.plot",
    "بايغمو_كور_دي": "pygmo.core.de",
    "بايغمو_كور_دي_1220": "pygmo.core.de1220",
    "بايغمو_كور_ديكومبوس": "pygmo.core.decompose",
    "بايغمو_كور_ديكومبوس_وريجينال_فيتنيس": "pygmo.core.decompose.original_fitness",
    "بايغمو_كور_ر_بوليسي": "pygmo.core.r_policy",
    "بايغمو_كور_ر_بوليسي_ريبلاك": "pygmo.core.r_policy.replace",
    "بايغمو_كور_ر_بوليسي_يس": "pygmo.core.r_policy.is_",
    "بايغمو_كور_ر_بوليسي_يكستراكت": "pygmo.core.r_policy.extract",
    "بايغمو_كور_راستريجين": "pygmo.core.rastrigin",
    "بايغمو_كور_روسينبروك": "pygmo.core.rosenbrock",
    "بايغمو_كور_رينج": "pygmo.core.ring",
    "بايغمو_كور_زدت": "pygmo.core.zdt",
    "بايغمو_كور_س_بوليسي": "pygmo.core.s_policy",
    "بايغمو_كور_س_بوليسي_سيليكت": "pygmo.core.s_policy.select",
    "بايغمو_كور_س_بوليسي_يس": "pygmo.core.s_policy.is_",
    "بايغمو_كور_س_بوليسي_يكستراكت": "pygmo.core.s_policy.extract",
    "بايغمو_كور_ساد": "pygmo.core.sade",
    "بايغمو_كور_ستشويفيل": "pygmo.core.schwefel",
    "بايغمو_كور_سجا": "pygmo.core.sga",
    "بايغمو_كور_سي": "pygmo.core.sea",
    "بايغمو_كور_سيك_2006": "pygmo.core.cec2006",
    "بايغمو_كور_سيك_2009": "pygmo.core.cec2009",
    "بايغمو_كور_سيك_2013": "pygmo.core.cec2013",
    "بايغمو_كور_سيك_2014": "pygmo.core.cec2014",
    "بايغمو_كور_سيليكت_بيست": "pygmo.core.select_best",
    "بايغمو_كور_سيمولاتيد_انيلينج": "pygmo.core.simulated_annealing",
    "بايغمو_كور_فري_فورم": "pygmo.core.free_form",
    "بايغمو_كور_فري_فورم_أضف_فيرتيكس": "pygmo.core.free_form.add_vertex",
    "بايغمو_كور_فري_فورم_أضف_يدج": "pygmo.core.free_form.add_edge",
    "بايغمو_كور_فري_فورم_احذف_يدج": "pygmo.core.free_form.remove_edge",
    "بايغمو_كور_فري_فورم_ار_ادجاسينت": "pygmo.core.free_form.are_adjacent",
    "بايغمو_كور_فري_فورم_جلب_يدج_ويغت": "pygmo.core.free_form.get_edge_weight",
    "بايغمو_كور_فري_فورم_ضبط_كل_ويغتس": "pygmo.core.free_form.set_all_weights",
    "بايغمو_كور_فري_فورم_ضبط_ويغت": "pygmo.core.free_form.set_weight",
    "بايغمو_كور_فري_فورم_نوم_فيرتيسيس": "pygmo.core.free_form.num_vertices",
    "بايغمو_كور_فولي_كونيكتيد": "pygmo.core.fully_connected",
    "بايغمو_كور_فولي_كونيكتيد_جلب_ويغت": "pygmo.core.fully_connected.get_weight",
    "بايغمو_كور_فير_ريبلاك": "pygmo.core.fair_replace",
    "بايغمو_كور_كسترس_سيلف_ادابتيف": "pygmo.core.cstrs_self_adaptive",
    "بايغمو_كور_كسنيس": "pygmo.core.xnes",
    "بايغمو_كور_كمايس": "pygmo.core.cmaes",
    "بايغمو_كور_كمايس_ضبط_بف": "pygmo.core.cmaes.set_bfe",
    "بايغمو_كور_كومباس_سيرتش": "pygmo.core.compass_search",
    "بايغمو_كور_كومباس_سيرتش_جلب_أقصى_فيفالس": "pygmo.core.compass_search.get_max_fevals",
    "بايغمو_كور_كومباس_سيرتش_جلب_إيقاف_مدى": "pygmo.core.compass_search.get_stop_range",
    "بايغمو_كور_كومباس_سيرتش_جلب_بدء_مدى": "pygmo.core.compass_search.get_start_range",
    "بايغمو_كور_كومباس_سيرتش_جلب_ريدوكتيون_كويف": "pygmo.core.compass_search.get_reduction_coeff",
    "بايغمو_كور_كومباس_سيرتش_جلب_فيربوسيتي": "pygmo.core.compass_search.get_verbosity",
    "بايغمو_كور_كومباس_سيرتش_ضبط_عشوائي_سر_سيد": "pygmo.core.compass_search.set_random_sr_seed",
    "بايغمو_كور_لوكسان_فلسيك_1": "pygmo.core.luksan_vlcek1",
    "بايغمو_كور_لينارد_جونيس": "pygmo.core.lennard_jones",
    "بايغمو_كور_ماكو": "pygmo.core.maco",
    "بايغمو_كور_مبه": "pygmo.core.mbh",
    "بايغمو_كور_مبه_جلب_بيرتورب": "pygmo.core.mbh.get_perturb",
    "بايغمو_كور_مبه_ضبط_بيرتورب": "pygmo.core.mbh.set_perturb",
    "بايغمو_كور_مويد": "pygmo.core.moead",
    "بايغمو_كور_مويد_جين": "pygmo.core.moead_gen",
    "بايغمو_كور_ميجراتيون_نوع": "pygmo.core.migration_type",
    "بايغمو_كور_ميجرانت_هاندلينج": "pygmo.core.migrant_handling",
    "بايغمو_كور_ميمبير_بف": "pygmo.core.member_bfe",
    "بايغمو_كور_مينلب_راستريجين": "pygmo.core.minlp_rastrigin",
    "بايغمو_كور_نسبسو": "pygmo.core.nspso",
    "بايغمو_كور_نسجا_2": "pygmo.core.nsga2",
    "بايغمو_كور_نسجا_3": "pygmo.core.nsga3",
    "بايغمو_كور_نلوبت": "pygmo.core.nlopt",
    "بايغمو_كور_نلوبت_جلب_سولفير_اسم": "pygmo.core.nlopt.get_solver_name",
    "بايغمو_كور_نول_الجوريثم": "pygmo.core.null_algorithm",
    "بايغمو_كور_نول_بروبليم": "pygmo.core.null_problem",
    "بايغمو_كور_هف_2_د": "pygmo.core.hv2d",
    "بايغمو_كور_هف_3_د": "pygmo.core.hv3d",
    "بايغمو_كور_هفوفج": "pygmo.core.hvwfg",
    "بايغمو_كور_هوك_ستشيتكوسكي_71": "pygmo.core.hock_schittkowski_71",
    "بايغمو_كور_هيبيرفولوم": "pygmo.core.hypervolume",
    "بايغمو_كور_هيبيرفولوم_جريتيست_كونتريبوتور": "pygmo.core.hypervolume.greatest_contributor",
    "بايغمو_كور_هيبيرفولوم_جلب_بوينتس": "pygmo.core.hypervolume.get_points",
    "بايغمو_كور_هيبيرفولوم_ريفبوينت": "pygmo.core.hypervolume.refpoint",
    "بايغمو_كور_هيبيرفولوم_كومبوت": "pygmo.core.hypervolume.compute",
    "بايغمو_كور_هيبيرفولوم_كونتريبوتيونس": "pygmo.core.hypervolume.contributions",
    "بايغمو_كور_هيبيرفولوم_ليست_كونتريبوتور": "pygmo.core.hypervolume.least_contributor",
    "بايغمو_كور_هيبيرفولوم_يكسكلوسيف": "pygmo.core.hypervolume.exclusive",
    "بايغمو_كور_وفج": "pygmo.core.wfg",
    "بايغمو_كور_ونكونسترين": "pygmo.core.unconstrain",
    "بايغمو_كور_ونكونيكتيد": "pygmo.core.unconnected",
    "بايغمو_كور_يبوبت": "pygmo.core.ipopt",
    "بايغمو_كور_يبوبت_جلب_آخر_وبت_نتيجة": "pygmo.core.ipopt.get_last_opt_result",
    "بايغمو_كور_يبوبت_جلب_نص_خيارات": "pygmo.core.ipopt.get_string_options",
    "بايغمو_كور_يبوبت_جلب_نوميريك_خيارات": "pygmo.core.ipopt.get_numeric_options",
    "بايغمو_كور_يبوبت_جلب_ينتيجير_خيارات": "pygmo.core.ipopt.get_integer_options",
    "بايغمو_كور_يبوبت_ريسيت_نص_خيارات": "pygmo.core.ipopt.reset_string_options",
    "بايغمو_كور_يبوبت_ريسيت_نوميريك_خيارات": "pygmo.core.ipopt.reset_numeric_options",
    "بايغمو_كور_يبوبت_ريسيت_ينتيجير_خيارات": "pygmo.core.ipopt.reset_integer_options",
    "بايغمو_كور_يبوبت_ضبط_نص_خيار": "pygmo.core.ipopt.set_string_option",
    "بايغمو_كور_يبوبت_ضبط_نص_خيارات": "pygmo.core.ipopt.set_string_options",
    "بايغمو_كور_يبوبت_ضبط_نوميريك_خيار": "pygmo.core.ipopt.set_numeric_option",
    "بايغمو_كور_يبوبت_ضبط_نوميريك_خيارات": "pygmo.core.ipopt.set_numeric_options",
    "بايغمو_كور_يبوبت_ضبط_ينتيجير_خيار": "pygmo.core.ipopt.set_integer_option",
    "بايغمو_كور_يبوبت_ضبط_ينتيجير_خيارات": "pygmo.core.ipopt.set_integer_options",
    "بايغمو_كور_يسلاند": "pygmo.core.island",
    "بايغمو_كور_يسلاند_جلب_الجوريثم": "pygmo.core.island.get_algorithm",
    "بايغمو_كور_يسلاند_جلب_بوبولاتيون": "pygmo.core.island.get_population",
    "بايغمو_كور_يسلاند_جلب_ر_بوليسي": "pygmo.core.island.get_r_policy",
    "بايغمو_كور_يسلاند_جلب_س_بوليسي": "pygmo.core.island.get_s_policy",
    "بايغمو_كور_يسلاند_ضبط_الجوريثم": "pygmo.core.island.set_algorithm",
    "بايغمو_كور_يسلاند_ضبط_بوبولاتيون": "pygmo.core.island.set_population",
    "بايغمو_كور_يسلاند_يس": "pygmo.core.island.is_",
    "بايغمو_كور_يسلاند_يكستراكت": "pygmo.core.island.extract",
    "بايغمو_كور_يفولف_ستاتوس": "pygmo.core.evolve_status",
    "بايغمو_كور_ينفينتوري": "pygmo.core.inventory",
    "بايغمو_كور_يهس": "pygmo.core.ihs",
}

PYGMO_CONSTS = {
}

IMPORT_MODULES = ['pygmo', 'pygmo.core', 'pygmo.plotting']
IMPORT_CHECK = r"(?<![\w.])(?:pygmo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGMO_HELP = [
    "# pygmo - تحسين متوازٍ",
]

_PYGMO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygmo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGMO_CONSTS:
        return PYGMO_CONSTS[word]
    if word in PYGMO_FUNCS:
        return PYGMO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGMO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGMO_TOKEN.sub(_pygmo_replace, text)
